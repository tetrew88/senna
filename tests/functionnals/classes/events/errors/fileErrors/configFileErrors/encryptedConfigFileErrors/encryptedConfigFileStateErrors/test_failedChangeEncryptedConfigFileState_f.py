"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedChangeEncryptedConfigFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEncryptedConfigFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEncryptedConfigFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEncryptedConfigFileState
    target = EncryptedConfigFileTarget()
