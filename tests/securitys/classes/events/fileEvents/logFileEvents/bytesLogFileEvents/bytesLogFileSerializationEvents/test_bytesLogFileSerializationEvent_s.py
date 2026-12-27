"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileSerializationEvent
    target = BytesLogFileTarget()
