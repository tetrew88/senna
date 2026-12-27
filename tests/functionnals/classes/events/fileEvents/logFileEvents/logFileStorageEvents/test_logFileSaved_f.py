"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileSaved
    target = LogFileTarget()
