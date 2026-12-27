"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.invalidBytesFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBytesFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBytesFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidBytesFileChecksum
    target = BytesFileTarget()
