"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedKillSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedKillSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedKillSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedKillSennaProcess
    target = SennaProcessTarget()
