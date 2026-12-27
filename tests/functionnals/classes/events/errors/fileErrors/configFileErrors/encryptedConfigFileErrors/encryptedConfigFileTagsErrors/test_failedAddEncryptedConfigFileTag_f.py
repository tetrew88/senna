"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.failedAddEncryptedConfigFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddEncryptedConfigFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddEncryptedConfigFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddEncryptedConfigFileTag
    target = EncryptedConfigFileTarget()
