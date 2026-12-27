"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFilePermissions
    target = EncryptedFileTarget()
