"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileSerializationEvent
    target = BytesConfigFileTarget()
