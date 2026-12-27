"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileTagsUpdated
    target = EncryptedConfigFileTarget()
