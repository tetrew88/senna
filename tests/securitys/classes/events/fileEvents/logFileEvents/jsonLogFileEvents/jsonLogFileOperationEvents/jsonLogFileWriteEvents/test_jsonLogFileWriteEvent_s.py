"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileWriteEvent
    target = JsonLogFileTarget()
