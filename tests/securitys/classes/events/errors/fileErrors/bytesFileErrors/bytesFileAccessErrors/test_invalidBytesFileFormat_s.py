"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.invalidBytesFileFormat import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBytesFileFormat_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBytesFileFormat

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBytesFileFormat
    target = BytesFileTarget()
