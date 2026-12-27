"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileSaved
    target = BytesLogFileTarget()
