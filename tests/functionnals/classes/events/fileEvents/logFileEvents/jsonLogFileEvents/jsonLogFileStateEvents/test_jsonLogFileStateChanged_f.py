"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileStateChanged
    target = JsonLogFileTarget()
