"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.invalidBytesConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBytesConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBytesConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBytesConfigFileChecksum
    target = BytesConfigFileTarget()
