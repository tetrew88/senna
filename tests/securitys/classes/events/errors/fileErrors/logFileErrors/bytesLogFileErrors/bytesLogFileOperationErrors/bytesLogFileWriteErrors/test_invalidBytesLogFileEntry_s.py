"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.invalidBytesLogFileEntry import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBytesLogFileEntry_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBytesLogFileEntry

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBytesLogFileEntry
    target = BytesLogFileTarget()
