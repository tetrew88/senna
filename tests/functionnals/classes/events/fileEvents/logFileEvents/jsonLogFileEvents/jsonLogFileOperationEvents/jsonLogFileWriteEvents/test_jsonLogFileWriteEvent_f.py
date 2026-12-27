"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileWriteEvent
    target = JsonLogFileTarget()
