"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.invalidLogFileEntry import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidLogFileEntry_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidLogFileEntry

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidLogFileEntry
    target = LogFileTarget()
