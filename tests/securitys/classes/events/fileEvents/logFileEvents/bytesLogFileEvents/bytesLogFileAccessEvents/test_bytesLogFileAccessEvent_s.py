"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileAccessEvent
    target = BytesLogFileTarget()
