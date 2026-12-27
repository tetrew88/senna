"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedChangeSennaHostState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSennaHostState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSennaHostState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSennaHostState
    target = SennaHostTarget()
