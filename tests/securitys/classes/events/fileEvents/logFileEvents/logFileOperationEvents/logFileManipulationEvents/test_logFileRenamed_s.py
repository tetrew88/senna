"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileRenamed
    target = LogFileTarget()
