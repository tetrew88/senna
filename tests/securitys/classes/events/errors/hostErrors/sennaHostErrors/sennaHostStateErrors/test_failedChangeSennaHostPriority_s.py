"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedChangeSennaHostPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSennaHostPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSennaHostPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSennaHostPriority
    target = SennaHostTarget()
