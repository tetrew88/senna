"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.invalidBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBytesLogFile
    target = BytesLogFileTarget()
