"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modSerializationEvents.modSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModSerializationEvent
    target = ModTarget()
