"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileChecksumVerified
    target = EncryptedConfigFileTarget()
