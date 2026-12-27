"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileSaved
    target = JsonLogFileTarget()
