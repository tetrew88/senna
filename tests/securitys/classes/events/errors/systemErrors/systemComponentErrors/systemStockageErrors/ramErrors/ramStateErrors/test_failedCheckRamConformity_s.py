"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedCheckRamConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckRamConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckRamConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckRamConformity
    target = RamTarget()
