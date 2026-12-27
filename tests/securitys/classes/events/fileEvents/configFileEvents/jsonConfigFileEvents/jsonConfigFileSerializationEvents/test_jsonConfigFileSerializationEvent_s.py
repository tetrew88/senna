"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileSerializationEvent
    target = JsonConfigFileTarget()
