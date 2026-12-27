"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileExtension
    target = EncryptedFileTarget()
