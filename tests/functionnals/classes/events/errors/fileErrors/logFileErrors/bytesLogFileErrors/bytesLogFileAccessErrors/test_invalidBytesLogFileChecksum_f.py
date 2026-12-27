"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.invalidBytesLogFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBytesLogFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBytesLogFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidBytesLogFileChecksum
    target = BytesLogFileTarget()
