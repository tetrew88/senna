"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.ramMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamMetadataError
    target = RamTarget()
