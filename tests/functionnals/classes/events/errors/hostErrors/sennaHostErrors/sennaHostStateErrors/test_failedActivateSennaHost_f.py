"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedActivateSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateSennaHost
    target = SennaHostTarget()
