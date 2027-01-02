"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessSerializationEvents.personAccessSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessSerializationEvent
    target = PersonAccessTarget()
