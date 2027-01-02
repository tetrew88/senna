"""extra import"""
import unittest

"""core imports"""
from classes.tools.personTools.personTool import *
from tests.commons.commonToolTests_s import *

class Test_personTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the PersonTool

            heritage:
                CommonToolTests_s

            test list:
                dates written by the user
    """

    coreClass = PersonTool

    def setUp(self):
        self.lockedTool = PersonTool()

    def test_security_bad_dates(self):
        for text in ["8/3/2019\n9/3/2019", "1/1/99999", "'; drop", "٨/٣/٢٠١٩", "-1/3/2019", "a" * 100000]:
            assert PersonTool.read_date(text) == "", text[:20]
