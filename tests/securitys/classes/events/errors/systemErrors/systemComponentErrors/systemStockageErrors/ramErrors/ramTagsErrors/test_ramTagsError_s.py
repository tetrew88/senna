"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.ramTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamTagsError
    target = RamTarget()
