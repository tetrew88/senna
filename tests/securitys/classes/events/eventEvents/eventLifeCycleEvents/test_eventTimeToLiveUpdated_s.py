"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventTimeToLiveUpdated
    target = EventTarget()
