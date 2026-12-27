"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedUpdateSennaHostTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaHostTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaHostTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaHostTimeToLive
    target = SennaHostTarget()
