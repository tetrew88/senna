"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileInspected
    target = JsonLogFileTarget()
