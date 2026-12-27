"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileOperationEvent
    target = LogFileTarget()
