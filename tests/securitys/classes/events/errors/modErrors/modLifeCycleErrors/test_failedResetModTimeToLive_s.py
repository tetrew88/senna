"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedResetModTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetModTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetModTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetModTimeToLive
    target = ModTarget()
