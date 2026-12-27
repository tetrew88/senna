"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventDispatched import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventDispatched_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventDispatched

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventDispatched
    target = EventTarget()
