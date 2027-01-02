"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedUpdateChildModeTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateChildModeTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateChildModeTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateChildModeTimeToLive
    target = ChildModeTarget()
