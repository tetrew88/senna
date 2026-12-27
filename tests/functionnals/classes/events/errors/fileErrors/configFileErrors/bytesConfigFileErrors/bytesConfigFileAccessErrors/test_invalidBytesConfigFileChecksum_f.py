"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.invalidBytesConfigFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBytesConfigFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBytesConfigFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidBytesConfigFileChecksum
    target = BytesConfigFileTarget()
