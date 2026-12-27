"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.invalidEncryptedConfigFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEncryptedConfigFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEncryptedConfigFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidEncryptedConfigFileChecksum
    target = EncryptedConfigFileTarget()
