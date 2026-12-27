"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventFiltered import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventFiltered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventFiltered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventFiltered
    target = EventTarget()
