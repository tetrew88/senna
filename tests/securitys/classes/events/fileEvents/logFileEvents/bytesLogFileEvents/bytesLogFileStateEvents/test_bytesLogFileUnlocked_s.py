"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileUnlocked
    target = BytesLogFileTarget()
