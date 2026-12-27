"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileStorageEvent
    target = JsonLogFileTarget()
