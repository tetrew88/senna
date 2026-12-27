"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileChecksumVerified
    target = EncryptedConfigFileTarget()
