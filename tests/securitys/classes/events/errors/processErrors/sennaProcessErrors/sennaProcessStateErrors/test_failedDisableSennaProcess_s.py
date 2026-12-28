"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedDisableSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableSennaProcess
    target = SennaProcessTarget()
