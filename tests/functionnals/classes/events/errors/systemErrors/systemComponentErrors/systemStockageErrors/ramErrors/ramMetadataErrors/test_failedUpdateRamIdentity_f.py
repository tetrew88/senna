"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRamIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRamIdentity
    target = RamTarget()
