"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedGetRamInformations import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetRamInformations_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetRamInformations

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGetRamInformations
    target = RamTarget()
