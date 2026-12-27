"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileDeleted
    target = BytesLogFileTarget()
