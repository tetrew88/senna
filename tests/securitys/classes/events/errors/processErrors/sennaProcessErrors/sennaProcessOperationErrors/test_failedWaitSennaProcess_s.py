"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedWaitSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWaitSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWaitSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWaitSennaProcess
    target = SennaProcessTarget()
