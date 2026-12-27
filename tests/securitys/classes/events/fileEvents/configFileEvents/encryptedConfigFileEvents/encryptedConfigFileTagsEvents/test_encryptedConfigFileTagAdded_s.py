"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileTagAdded
    target = EncryptedConfigFileTarget()
