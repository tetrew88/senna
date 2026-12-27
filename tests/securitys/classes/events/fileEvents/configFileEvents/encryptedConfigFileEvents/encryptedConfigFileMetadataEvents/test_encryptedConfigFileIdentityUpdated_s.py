"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileIdentityUpdated
    target = EncryptedConfigFileTarget()
