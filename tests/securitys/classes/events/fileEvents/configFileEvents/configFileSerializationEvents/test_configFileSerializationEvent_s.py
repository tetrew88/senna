"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileSerializationEvent
    target = ConfigFileTarget()
