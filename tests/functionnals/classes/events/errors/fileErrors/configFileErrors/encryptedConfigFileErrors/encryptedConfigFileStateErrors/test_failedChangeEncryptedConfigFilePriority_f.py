"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedChangeEncryptedConfigFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEncryptedConfigFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEncryptedConfigFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEncryptedConfigFilePriority
    target = EncryptedConfigFileTarget()
