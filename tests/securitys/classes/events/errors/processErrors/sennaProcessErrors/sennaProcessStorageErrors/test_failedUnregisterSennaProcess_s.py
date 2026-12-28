"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedUnregisterSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterSennaProcess
    target = SennaProcessTarget()
