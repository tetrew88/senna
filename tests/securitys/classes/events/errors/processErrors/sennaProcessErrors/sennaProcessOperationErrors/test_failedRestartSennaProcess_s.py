"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedRestartSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRestartSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRestartSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRestartSennaProcess
    target = SennaProcessTarget()
