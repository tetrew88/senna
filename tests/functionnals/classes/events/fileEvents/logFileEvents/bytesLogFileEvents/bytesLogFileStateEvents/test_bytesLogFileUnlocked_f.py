"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileUnlocked
    target = BytesLogFileTarget()
