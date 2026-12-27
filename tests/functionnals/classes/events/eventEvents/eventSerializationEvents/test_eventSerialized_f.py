"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventSerialized
    target = EventTarget()
