"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileNotConform
    target = EncryptedConfigFileTarget()
