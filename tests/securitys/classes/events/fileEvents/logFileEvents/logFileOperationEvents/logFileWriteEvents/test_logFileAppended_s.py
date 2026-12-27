"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileWriteEvents.logFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileAppended
    target = LogFileTarget()
