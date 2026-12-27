"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileSerializationEvent
    target = JsonFileTarget()
