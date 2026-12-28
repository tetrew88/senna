"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedLockSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockSennaProcess
    target = SennaProcessTarget()
