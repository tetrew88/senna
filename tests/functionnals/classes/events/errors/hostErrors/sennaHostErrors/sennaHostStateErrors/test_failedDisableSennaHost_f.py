"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedDisableSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableSennaHost
    target = SennaHostTarget()
