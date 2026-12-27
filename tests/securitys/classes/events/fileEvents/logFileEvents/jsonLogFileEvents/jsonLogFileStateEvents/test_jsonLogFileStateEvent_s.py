"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileStateEvent
    target = JsonLogFileTarget()
