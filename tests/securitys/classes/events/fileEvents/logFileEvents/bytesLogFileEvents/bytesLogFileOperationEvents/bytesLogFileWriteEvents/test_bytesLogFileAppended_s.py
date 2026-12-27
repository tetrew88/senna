"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileAppended
    target = BytesLogFileTarget()
