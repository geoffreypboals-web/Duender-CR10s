import unittest

import step_to_manual as m

STEP = """ISO-10303-21;
HEADER; ENDSEC;
DATA;
#1=PRODUCT('r','Robot Arm','',(#9));
#2=PRODUCT('b','Base','',(#9));
#3=PRODUCT('s','Screw M3','',(#9));
#4=PRODUCT_DEFINITION_FORMATION('','',#1);
#5=PRODUCT_DEFINITION_FORMATION('','',#2);
#6=PRODUCT_DEFINITION_FORMATION('','',#3);
#11=PRODUCT_DEFINITION('d','',#4,#10);
#12=PRODUCT_DEFINITION('d','',#5,#10);
#13=PRODUCT_DEFINITION('d','',#6,#10);
#20=NEXT_ASSEMBLY_USAGE_OCCURRENCE('1','a','',#11,#12,$);
#21=NEXT_ASSEMBLY_USAGE_OCCURRENCE('2','b','',#12,#13,$);
#22=NEXT_ASSEMBLY_USAGE_OCCURRENCE('3','c','',#12,#13,$);
ENDSEC;
END-ISO-10303-21;
"""

EXAMPLE = "# Guide\n\n### Step 1: Frame\n\n* 4 x bolt\n\n### Step 2: Top\n\n* nut\n"


class Test(unittest.TestCase):
    def build(self, style):
        names, children, roots = m.build_tree(m.parse_step(STEP))
        return m.render(names, children, roots, style, "T")

    def test_default(self):
        out = self.build(m.DEFAULT_STYLE)
        self.assertIn("## Step 1: Build Base", out)
        self.assertIn("- 2 x Screw M3", out)
        self.assertIn("- 1 x Base", out)

    def test_example_style(self):
        style = m.read_style(EXAMPLE)
        self.assertEqual((style["step_level"], style["bullet"]), (3, "*"))
        out = self.build(style)
        self.assertIn("### Step 2: Build Robot Arm", out)
        self.assertIn("* 2 x Screw M3", out)


if __name__ == "__main__":
    unittest.main()
