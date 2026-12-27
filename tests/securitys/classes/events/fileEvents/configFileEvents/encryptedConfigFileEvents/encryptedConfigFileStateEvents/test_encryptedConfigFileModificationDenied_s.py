"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileModificationDenied
    target = EncryptedConfigFileTarget()
