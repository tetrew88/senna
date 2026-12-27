"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileRead
    target = EncryptedConfigFileTarget()
