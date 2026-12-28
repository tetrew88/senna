"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedUpdateModTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModTimeToLive
    target = ModTarget()
