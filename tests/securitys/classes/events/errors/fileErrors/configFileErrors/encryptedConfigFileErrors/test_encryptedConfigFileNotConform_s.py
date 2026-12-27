"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileNotConform
    target = EncryptedConfigFileTarget()
