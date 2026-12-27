"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileRequiredKeysUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileRequiredKeysUpdated
    target = EncryptedConfigFileTarget()
