"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileSerializationEvent
    target = JsonConfigFileTarget()
