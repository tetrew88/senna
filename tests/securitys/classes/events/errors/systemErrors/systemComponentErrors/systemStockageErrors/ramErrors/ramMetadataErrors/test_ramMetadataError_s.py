"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.ramMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamMetadataError
    target = RamTarget()
