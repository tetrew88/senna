"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventTimeToLiveUpdated
    target = EventTarget()
