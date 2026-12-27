"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileIdentityUpdated
    target = EncryptedConfigFileTarget()
