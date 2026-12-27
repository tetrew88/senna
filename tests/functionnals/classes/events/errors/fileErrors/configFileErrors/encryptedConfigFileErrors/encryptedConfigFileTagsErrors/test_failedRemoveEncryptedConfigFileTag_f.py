"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.failedRemoveEncryptedConfigFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveEncryptedConfigFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveEncryptedConfigFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveEncryptedConfigFileTag
    target = EncryptedConfigFileTarget()
