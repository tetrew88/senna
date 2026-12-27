"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileDeleted
    target = LogFileTarget()
