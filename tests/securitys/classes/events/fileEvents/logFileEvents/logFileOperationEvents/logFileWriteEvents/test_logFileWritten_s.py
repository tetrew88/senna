"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileWriteEvents.logFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileWritten
    target = LogFileTarget()
