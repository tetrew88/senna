"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedResetSennaHostTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetSennaHostTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetSennaHostTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetSennaHostTimeToLive
    target = SennaHostTarget()
