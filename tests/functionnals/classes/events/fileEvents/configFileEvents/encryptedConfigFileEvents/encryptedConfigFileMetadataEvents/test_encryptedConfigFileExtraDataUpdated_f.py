"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileExtraDataUpdated
    target = EncryptedConfigFileTarget()
