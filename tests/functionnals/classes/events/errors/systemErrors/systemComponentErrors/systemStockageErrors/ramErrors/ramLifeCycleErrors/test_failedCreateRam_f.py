"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCreateRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateRam
    target = RamTarget()
