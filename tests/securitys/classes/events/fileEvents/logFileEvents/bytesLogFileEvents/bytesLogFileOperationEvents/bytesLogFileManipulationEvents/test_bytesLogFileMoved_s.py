"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileMoved
    target = BytesLogFileTarget()
