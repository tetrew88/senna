"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileTagRemoved
    target = EncryptedConfigFileTarget()
