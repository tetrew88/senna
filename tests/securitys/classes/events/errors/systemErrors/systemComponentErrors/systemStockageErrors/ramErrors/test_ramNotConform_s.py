"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamNotConform
    target = RamTarget()
