"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileWriteEvents.bytesFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileWriteEvent
    target = BytesFileTarget()
