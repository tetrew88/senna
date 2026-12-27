"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.failedComputeBytesConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeBytesConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeBytesConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeBytesConfigFileChecksum
    target = BytesConfigFileTarget()
