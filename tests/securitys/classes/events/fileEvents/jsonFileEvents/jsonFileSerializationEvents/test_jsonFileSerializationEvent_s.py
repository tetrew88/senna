"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileSerializationEvent
    target = JsonFileTarget()
