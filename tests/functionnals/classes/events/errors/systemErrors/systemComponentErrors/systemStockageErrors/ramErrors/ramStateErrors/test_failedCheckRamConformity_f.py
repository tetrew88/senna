"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedCheckRamConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckRamConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckRamConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckRamConformity
    target = RamTarget()
