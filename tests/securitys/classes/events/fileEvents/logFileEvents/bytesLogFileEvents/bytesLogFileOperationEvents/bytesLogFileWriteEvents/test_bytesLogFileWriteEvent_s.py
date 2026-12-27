"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileWriteEvent
    target = BytesLogFileTarget()
