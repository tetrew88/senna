"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedStopSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopSennaProcess
    target = SennaProcessTarget()
