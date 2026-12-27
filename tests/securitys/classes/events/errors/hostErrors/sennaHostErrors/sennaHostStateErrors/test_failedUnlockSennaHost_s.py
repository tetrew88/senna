"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedUnlockSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockSennaHost
    target = SennaHostTarget()
