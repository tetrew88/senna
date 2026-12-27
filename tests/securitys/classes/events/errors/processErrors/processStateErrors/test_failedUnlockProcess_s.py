"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedUnlockProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockProcess
    target = ProcessTarget()
