"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileEvent
    target = JsonLogFileTarget()
