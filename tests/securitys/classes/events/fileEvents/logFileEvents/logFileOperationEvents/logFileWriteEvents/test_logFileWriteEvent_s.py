"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileWriteEvents.logFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileWriteEvent
    target = LogFileTarget()
