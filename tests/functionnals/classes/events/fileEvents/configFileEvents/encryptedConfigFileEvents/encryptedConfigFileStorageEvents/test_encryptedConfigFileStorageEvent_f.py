"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileStorageEvent
    target = EncryptedConfigFileTarget()
