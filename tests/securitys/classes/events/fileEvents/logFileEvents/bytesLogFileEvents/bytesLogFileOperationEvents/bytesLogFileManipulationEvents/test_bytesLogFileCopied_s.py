"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileCopied
    target = BytesLogFileTarget()
