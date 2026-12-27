"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedLockSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockSennaHost
    target = SennaHostTarget()
