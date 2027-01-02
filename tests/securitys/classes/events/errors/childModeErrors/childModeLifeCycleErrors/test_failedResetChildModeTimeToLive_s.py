"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedResetChildModeTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetChildModeTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetChildModeTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetChildModeTimeToLive
    target = ChildModeTarget()
