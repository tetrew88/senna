"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedUpdateChildModeTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateChildModeTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateChildModeTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateChildModeTimeToLive
    target = ChildModeTarget()
