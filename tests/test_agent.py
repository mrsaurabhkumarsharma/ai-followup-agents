import sys, pathlib, unittest
from datetime import date
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
import agent

class AgentTest(unittest.TestCase):
    def test_due_leads(self):
        sent = agent.run(root / "data" / "leads.csv", date(2026, 1, 10))
        self.assertEqual(sent, ["Asha Demo", "Ravi Sample"])

if __name__ == "__main__":
    unittest.main()
