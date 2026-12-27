"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileSaved
    target = LogFileTarget()
