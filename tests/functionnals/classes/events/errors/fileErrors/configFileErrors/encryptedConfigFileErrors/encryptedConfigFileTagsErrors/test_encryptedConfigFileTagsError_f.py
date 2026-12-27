"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.encryptedConfigFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileTagsError
    target = EncryptedConfigFileTarget()
