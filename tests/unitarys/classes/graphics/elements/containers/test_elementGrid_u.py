"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.elementGrid import *
from tests.commons.commonElementTests_u import *

class Test_elementGrid_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the ElementGrid

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                get rows count
    """

    coreClass = ElementGrid

    def test_get_rows_count(self):
        self.instance.update({"elementRows": 1, "containerSpacing": 0, "containerRowHeight": 100, "containerColumnWidth": 100, "containerColumns": 3})
        assert self.instance.get_rows_count(1000, 200) == 1

        for number in range(6):
            self.instance.add_element(GraphicElement(elementName=str(number), readOnly=False))

        # 2 rows of 100 and the title, then 6 rows on a narrow screen
        assert self.instance.get_rows_count(1000, 200) == 2
        assert self.instance.get_rows_count(200, 200) == 4
        assert self.instance.get_rows_count(200, 0) == 1
        self.instance.elementRows = 9
        assert self.instance.get_rows_count(200, 200) == 9
