"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedInitializeSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeSennaHost
    target = SennaHostTarget()
