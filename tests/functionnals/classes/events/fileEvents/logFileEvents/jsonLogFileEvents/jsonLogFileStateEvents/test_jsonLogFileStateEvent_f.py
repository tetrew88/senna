"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileStateEvent
    target = JsonLogFileTarget()
