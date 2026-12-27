"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.invalidBytesFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBytesFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBytesFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBytesFileChecksum
    target = BytesFileTarget()
