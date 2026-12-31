"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerSerializationEvents.elementManagerSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerSerializationEvent
    target = ElementManagerTarget()