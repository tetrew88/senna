"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedSaveSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveSennaProcess
    target = SennaProcessTarget()
