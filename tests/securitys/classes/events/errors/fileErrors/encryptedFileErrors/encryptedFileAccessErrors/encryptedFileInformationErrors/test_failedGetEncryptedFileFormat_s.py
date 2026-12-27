"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileFormat import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileFormat_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileFormat

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileFormat
    target = EncryptedFileTarget()
