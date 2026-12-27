"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassSerializationEvent
    target = MainClassTarget()
