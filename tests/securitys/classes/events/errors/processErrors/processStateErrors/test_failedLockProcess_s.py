"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedLockProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockProcess
    target = ProcessTarget()
