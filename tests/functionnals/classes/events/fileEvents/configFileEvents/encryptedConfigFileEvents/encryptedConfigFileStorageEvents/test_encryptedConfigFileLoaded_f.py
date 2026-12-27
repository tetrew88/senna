"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileLoaded
    target = EncryptedConfigFileTarget()
