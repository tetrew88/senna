"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventIgnored import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventIgnored_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventIgnored

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventIgnored
    target = EventTarget()
