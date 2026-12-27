"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileOperationEvent
    target = JsonLogFileTarget()
