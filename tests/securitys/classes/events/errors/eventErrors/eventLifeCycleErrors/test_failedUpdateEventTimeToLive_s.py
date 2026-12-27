"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedUpdateEventTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEventTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEventTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEventTimeToLive
    target = EventTarget()
