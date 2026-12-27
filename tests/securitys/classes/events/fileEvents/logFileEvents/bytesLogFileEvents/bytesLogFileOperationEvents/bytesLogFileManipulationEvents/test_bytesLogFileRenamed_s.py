"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileRenamed
    target = BytesLogFileTarget()
