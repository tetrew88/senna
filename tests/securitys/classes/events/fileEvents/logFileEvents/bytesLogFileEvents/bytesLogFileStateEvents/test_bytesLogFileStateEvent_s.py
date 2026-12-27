"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileStateEvent
    target = BytesLogFileTarget()
