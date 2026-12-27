"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileDirectory
    target = EncryptedFileTarget()
