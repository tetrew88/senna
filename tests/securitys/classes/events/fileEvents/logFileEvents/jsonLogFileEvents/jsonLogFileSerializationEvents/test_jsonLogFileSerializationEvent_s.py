"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileSerializationEvent
    target = JsonLogFileTarget()
