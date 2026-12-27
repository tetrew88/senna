"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.systemStockageMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageMetadataError
    target = SystemStockageTarget()
