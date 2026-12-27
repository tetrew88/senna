"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFilePriorityChanged
    target = BytesLogFileTarget()
