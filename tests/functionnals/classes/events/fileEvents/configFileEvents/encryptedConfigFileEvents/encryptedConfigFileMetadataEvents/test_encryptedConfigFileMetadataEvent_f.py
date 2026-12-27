"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileMetadataEvent
    target = EncryptedConfigFileTarget()
