"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileAttributeNotConform
    target = EncryptedConfigFileTarget()
