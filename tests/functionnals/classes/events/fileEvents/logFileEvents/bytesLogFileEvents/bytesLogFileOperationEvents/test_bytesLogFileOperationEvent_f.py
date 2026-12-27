"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileOperationEvent
    target = BytesLogFileTarget()
