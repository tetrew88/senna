"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventFiltered import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventFiltered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventFiltered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventFiltered
    target = EventTarget()
