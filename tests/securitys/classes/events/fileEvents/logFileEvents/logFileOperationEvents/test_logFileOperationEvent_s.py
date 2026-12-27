"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileOperationEvent
    target = LogFileTarget()
