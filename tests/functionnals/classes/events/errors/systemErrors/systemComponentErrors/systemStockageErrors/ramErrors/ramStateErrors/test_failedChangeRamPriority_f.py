"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeRamPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeRamPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeRamPriority
    target = RamTarget()
