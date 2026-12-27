"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedInitializeSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeSennaHost
    target = SennaHostTarget()
