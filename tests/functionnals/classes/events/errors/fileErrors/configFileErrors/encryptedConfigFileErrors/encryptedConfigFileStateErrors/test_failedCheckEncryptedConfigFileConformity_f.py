"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedCheckEncryptedConfigFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedConfigFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedConfigFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedConfigFileConformity
    target = EncryptedConfigFileTarget()
