"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileTagsEvent
    target = JsonLogFileTarget()
