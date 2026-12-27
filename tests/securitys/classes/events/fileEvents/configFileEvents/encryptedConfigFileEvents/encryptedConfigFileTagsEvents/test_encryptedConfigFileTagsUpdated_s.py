"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileTagsUpdated
    target = EncryptedConfigFileTarget()
