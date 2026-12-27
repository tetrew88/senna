"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.systemStockageTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageTagsError
    target = SystemStockageTarget()
