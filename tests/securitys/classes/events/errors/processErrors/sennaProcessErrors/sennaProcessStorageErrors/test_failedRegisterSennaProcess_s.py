"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedRegisterSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterSennaProcess
    target = SennaProcessTarget()
