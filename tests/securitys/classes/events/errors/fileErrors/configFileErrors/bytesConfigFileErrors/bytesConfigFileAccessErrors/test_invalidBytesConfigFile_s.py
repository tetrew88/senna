"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.invalidBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBytesConfigFile
    target = BytesConfigFileTarget()
