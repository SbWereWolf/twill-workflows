import pathlib,subprocess,sys,unittest
class Greeting(unittest.TestCase):
 def run_cli(self,*args):return subprocess.check_output([sys.executable,'-S',str(pathlib.Path(__file__).with_name('greet.py')),*args],text=True)
 def test_name(self):self.assertEqual(self.run_cli('Ada'),'Hello, Ada!\n')
 def test_noargs(self):self.assertEqual(self.run_cli(),'Hello!\n')
if __name__=='__main__':unittest.main()
