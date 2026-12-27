"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRamIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRamIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRamIdentity
    target = RamTarget()
