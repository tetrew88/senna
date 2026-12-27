"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.missingBytesConfigFileKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_missingBytesConfigFileKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MissingBytesConfigFileKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MissingBytesConfigFileKeys
    target = BytesConfigFileTarget()
