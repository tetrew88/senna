"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileAccessEvent
    target = JsonLogFileTarget()
