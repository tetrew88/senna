"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventTimeToLiveResetted
    target = EventTarget()
