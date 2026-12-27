"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFilePathUpdated
    target = EncryptedConfigFileTarget()
