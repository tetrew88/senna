"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedResetChildModeTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetChildModeTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetChildModeTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetChildModeTimeToLive
    target = ChildModeTarget()
