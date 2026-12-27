"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.invalidBytesLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBytesLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBytesLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBytesLogFileChecksum
    target = BytesLogFileTarget()
