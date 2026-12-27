"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileWriteEvents.bytesFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileWriteEvent
    target = BytesFileTarget()
