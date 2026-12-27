"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventEvent
    target = EventTarget()
