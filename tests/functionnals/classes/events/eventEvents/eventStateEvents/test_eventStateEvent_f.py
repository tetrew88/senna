"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventStateEvent
    target = EventTarget()
