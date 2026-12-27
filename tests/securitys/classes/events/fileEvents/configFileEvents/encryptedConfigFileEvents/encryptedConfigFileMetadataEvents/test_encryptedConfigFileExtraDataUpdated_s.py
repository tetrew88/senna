"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileExtraDataUpdated
    target = EncryptedConfigFileTarget()
