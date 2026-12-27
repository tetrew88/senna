"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.systemStockageMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageMetadataError
    target = SystemStockageTarget()
