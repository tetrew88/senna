"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedSaveSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveSennaProcess
    target = SennaProcessTarget()
