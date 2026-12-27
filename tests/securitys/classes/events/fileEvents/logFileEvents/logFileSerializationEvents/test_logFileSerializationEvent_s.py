"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileSerializationEvent
    target = LogFileTarget()
