"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileSaved
    target = JsonLogFileTarget()
