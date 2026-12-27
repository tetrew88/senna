"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedConfigFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedConfigFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedConfigFileModificationDatetime
    target = EncryptedConfigFileTarget()
