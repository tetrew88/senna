"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileWriteEvent
    target = BytesLogFileTarget()
