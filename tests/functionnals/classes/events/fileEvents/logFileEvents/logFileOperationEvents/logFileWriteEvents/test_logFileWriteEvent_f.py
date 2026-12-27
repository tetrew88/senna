"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileWriteEvents.logFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileWriteEvent
    target = LogFileTarget()
