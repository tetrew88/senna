"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedUnlockSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockSennaHost
    target = SennaHostTarget()
