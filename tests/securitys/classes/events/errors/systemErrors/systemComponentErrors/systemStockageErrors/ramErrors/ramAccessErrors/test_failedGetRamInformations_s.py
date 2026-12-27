"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedGetRamInformations import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetRamInformations_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetRamInformations

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetRamInformations
    target = RamTarget()
