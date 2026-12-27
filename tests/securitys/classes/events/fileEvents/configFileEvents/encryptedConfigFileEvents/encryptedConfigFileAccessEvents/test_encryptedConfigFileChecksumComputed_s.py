"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileChecksumComputed
    target = EncryptedConfigFileTarget()
