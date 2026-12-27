"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.systemStockageTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageTagsError
    target = SystemStockageTarget()
