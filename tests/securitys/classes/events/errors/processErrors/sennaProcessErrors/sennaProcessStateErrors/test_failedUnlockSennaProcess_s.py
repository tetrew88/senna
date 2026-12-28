"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedUnlockSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockSennaProcess
    target = SennaProcessTarget()
