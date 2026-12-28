"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedSuspendSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSuspendSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSuspendSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSuspendSennaProcess
    target = SennaProcessTarget()
