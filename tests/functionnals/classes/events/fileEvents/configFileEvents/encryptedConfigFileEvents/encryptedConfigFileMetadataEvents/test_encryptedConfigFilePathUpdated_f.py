"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFilePathUpdated
    target = EncryptedConfigFileTarget()
