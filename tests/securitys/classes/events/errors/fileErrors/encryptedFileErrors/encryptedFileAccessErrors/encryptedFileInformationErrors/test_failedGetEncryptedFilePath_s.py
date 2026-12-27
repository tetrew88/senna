"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFilePath
    target = EncryptedFileTarget()
