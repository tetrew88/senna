"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personSerializationEvents.personSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonSerializationEvent
    target = PersonTarget()
