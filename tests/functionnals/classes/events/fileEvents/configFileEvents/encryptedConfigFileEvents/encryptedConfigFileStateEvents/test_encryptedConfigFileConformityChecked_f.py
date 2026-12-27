"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileConformityChecked
    target = EncryptedConfigFileTarget()
