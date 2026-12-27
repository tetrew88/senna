"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileWritten
    target = BytesLogFileTarget()
