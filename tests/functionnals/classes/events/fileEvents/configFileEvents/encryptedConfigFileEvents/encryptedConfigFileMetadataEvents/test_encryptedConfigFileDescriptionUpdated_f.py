"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileDescriptionUpdated
    target = EncryptedConfigFileTarget()
