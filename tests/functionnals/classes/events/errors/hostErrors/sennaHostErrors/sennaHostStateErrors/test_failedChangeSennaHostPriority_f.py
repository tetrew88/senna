"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedChangeSennaHostPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSennaHostPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSennaHostPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSennaHostPriority
    target = SennaHostTarget()
