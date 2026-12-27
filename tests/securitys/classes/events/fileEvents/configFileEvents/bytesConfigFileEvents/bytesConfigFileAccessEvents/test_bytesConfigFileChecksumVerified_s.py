"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileChecksumVerified
    target = BytesConfigFileTarget()
