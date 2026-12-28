"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedStartSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartSennaProcess
    target = SennaProcessTarget()
