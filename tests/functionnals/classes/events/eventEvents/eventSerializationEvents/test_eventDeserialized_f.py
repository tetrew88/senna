"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventDeserialized
    target = EventTarget()
