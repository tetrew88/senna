"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedDisableSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableSennaHost
    target = SennaHostTarget()
