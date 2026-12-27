"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileAccessEvent
    target = JsonLogFileTarget()
