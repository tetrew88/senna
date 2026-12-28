"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.failedInspectSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectSennaProcess
    target = SennaProcessTarget()
