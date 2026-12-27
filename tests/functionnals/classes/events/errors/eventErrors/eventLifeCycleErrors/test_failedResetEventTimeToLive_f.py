"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedResetEventTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetEventTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetEventTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetEventTimeToLive
    target = EventTarget()
