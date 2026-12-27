"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystemTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemTimeToLive
    target = SystemTarget()
