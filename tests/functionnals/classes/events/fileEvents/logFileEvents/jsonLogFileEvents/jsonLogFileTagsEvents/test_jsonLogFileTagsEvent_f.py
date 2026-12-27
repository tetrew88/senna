"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileTagsEvent
    target = JsonLogFileTarget()
