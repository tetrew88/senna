"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileTagsEvents.encryptedConfigFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileTagAdded
    target = EncryptedConfigFileTarget()
