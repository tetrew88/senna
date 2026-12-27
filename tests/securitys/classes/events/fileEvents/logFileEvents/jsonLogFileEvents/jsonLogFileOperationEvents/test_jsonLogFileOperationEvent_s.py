"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileOperationEvent
    target = JsonLogFileTarget()
