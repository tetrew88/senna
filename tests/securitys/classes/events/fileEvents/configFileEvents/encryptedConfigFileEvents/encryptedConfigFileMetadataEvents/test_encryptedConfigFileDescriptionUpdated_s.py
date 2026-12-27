"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileDescriptionUpdated
    target = EncryptedConfigFileTarget()
