"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileSourceNameUpdated
    target = EncryptedConfigFileTarget()
