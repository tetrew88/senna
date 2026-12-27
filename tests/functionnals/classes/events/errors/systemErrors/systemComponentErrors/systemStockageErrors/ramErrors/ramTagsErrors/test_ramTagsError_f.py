"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.ramTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamTagsError
    target = RamTarget()
