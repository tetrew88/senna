"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedLoadSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadSennaProcess
    target = SennaProcessTarget()
