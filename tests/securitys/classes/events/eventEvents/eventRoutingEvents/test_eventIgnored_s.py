"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventIgnored import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventIgnored_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventIgnored

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventIgnored
    target = EventTarget()
