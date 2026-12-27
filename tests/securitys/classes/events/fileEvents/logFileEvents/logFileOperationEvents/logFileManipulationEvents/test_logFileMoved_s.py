"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileMoved
    target = LogFileTarget()
