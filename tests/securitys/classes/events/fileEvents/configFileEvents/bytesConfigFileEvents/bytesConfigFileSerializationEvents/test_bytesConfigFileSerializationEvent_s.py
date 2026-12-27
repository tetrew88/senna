"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileSerializationEvent
    target = BytesConfigFileTarget()
