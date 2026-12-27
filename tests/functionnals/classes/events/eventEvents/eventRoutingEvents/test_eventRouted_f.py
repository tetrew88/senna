"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventRouted import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventRouted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventRouted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventRouted
    target = EventTarget()
