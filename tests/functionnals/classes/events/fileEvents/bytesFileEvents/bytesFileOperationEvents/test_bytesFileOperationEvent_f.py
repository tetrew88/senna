"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileOperationEvent
    target = BytesFileTarget()
