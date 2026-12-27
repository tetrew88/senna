"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileCopied
    target = LogFileTarget()
