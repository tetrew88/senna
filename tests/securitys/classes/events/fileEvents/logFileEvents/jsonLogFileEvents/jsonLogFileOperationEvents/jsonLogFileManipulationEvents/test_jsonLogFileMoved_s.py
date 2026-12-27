"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileMoved
    target = JsonLogFileTarget()
