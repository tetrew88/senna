"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedLockSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockSennaHost
    target = SennaHostTarget()
