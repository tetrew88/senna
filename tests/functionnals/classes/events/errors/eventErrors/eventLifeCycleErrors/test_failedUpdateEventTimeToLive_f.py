"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedUpdateEventTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventTimeToLive
    target = EventTarget()
