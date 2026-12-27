"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileEvent
    target = JsonLogFileTarget()
