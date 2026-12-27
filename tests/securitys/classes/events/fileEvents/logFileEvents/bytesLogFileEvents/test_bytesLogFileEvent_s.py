"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileEvent
    target = BytesLogFileTarget()
