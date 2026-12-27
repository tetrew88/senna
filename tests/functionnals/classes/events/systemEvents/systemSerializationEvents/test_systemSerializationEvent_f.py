"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemSerializationEvent
    target = SystemTarget()
