"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedChangeSennaProcessState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSennaProcessState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSennaProcessState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSennaProcessState
    target = SennaProcessTarget()
