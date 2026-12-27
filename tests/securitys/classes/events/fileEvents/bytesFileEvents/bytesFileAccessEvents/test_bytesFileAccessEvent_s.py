"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileAccessEvent
    target = BytesFileTarget()
