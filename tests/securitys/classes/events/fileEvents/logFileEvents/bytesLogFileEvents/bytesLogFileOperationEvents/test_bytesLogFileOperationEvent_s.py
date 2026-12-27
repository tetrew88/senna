"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileOperationEvent
    target = BytesLogFileTarget()
