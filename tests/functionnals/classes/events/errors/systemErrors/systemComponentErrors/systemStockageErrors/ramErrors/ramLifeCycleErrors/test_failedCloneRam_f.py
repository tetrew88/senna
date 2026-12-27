"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCloneRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneRam
    target = RamTarget()
