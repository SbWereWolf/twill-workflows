"""Strict structural guard for A06 operator-selected analyzer receipts.

This verifies declaration completeness, NOT provider authenticity. Harness/Reviewer must
verify original report bytes, exact source/config and actual process execution.
"""
from __future__ import annotations
import re

STATES={'observed','unavailable','failed','stale','undetermined'}
HASH=re.compile(r'^[0-9a-f]{64}$')

def errors(receipt:dict|None,outcome:str)->list[str]:
    bad=[]
    if not isinstance(receipt,dict) or receipt.get('schema')!='twill-refactoring-tool-evidence-v1':
        return ['Missing/invalid operator-selected tool Evidence receipt']
    for key in ('operator_profile_ref','boundary_ref','baseline_state_id','candidate_state_id'):
        if not isinstance(receipt.get(key),str) or not receipt[key]:bad.append('Missing '+key)
    if not HASH.fullmatch(str(receipt.get('operator_profile_sha256',''))):bad.append('Wrong operator profile digest')
    selected=receipt.get('required_tool_ids')
    if not isinstance(selected,list) or not selected or len(selected)!=len(set(selected)) or any(not isinstance(x,str) or not x for x in selected):
        return bad+['Required tool list is missing/empty/duplicated']
    tools=receipt.get('tools')
    if not isinstance(tools,list) or len(tools)!=len(selected) or any(not isinstance(x,dict) for x in tools):
        return bad+['Required tool evidence set incomplete']
    tool_index={x.get('id'):x for x in tools}
    if set(tool_index)!=set(selected) or len(tool_index)!=len(tools):bad.append('Tool evidence does not match pinned required list')
    need_candidate=outcome=='improvement_verified'
    for tool_id in selected:
        item=tool_index.get(tool_id)
        if not item:continue
        if not item.get('actual_version') or not HASH.fullmatch(str(item.get('configuration_sha256',''))):
            bad.append(tool_id+': missing version/ruleset pin')
        for side in (('baseline','candidate') if need_candidate else ('baseline',)):
            obs=item.get(side)
            if not isinstance(obs,dict) or obs.get('status')!='observed' or obs.get('coverage')!='complete':
                bad.append(tool_id+': missing/incomplete '+side+' observation')
                continue
            ref=obs.get('raw_report_ref')
            if not isinstance(ref,dict) or not ref.get('path') or not HASH.fullmatch(str(ref.get('sha256',''))):
                bad.append(tool_id+': no verifiable raw '+side+' report reference')
            if obs.get('source_state_id')!=receipt.get(side+'_state_id'):
                bad.append(tool_id+': '+side+' from wrong source revision')
        if not need_candidate and outcome=='no_justified_opportunity' and receipt.get('baseline_state_id')!=receipt.get('candidate_state_id'):
            bad.append('Unchanged outcome must compare identical source state or supply a current candidate comparison')
    if outcome in ('improvement_verified','no_justified_opportunity') and receipt.get('architecture_new_violation') is not False:
        bad.append('Architecture new-violation absence was not established')
    return bad


def guard_tool_receipt(receipt:dict|None,outcome:str)->str|None:
    return 'denied_refactoring_tools_undetermined' if errors(receipt,outcome) else None
