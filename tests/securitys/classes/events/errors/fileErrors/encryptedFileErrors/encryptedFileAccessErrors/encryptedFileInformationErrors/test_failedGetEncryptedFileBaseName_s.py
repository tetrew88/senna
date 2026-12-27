"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileBaseName
    target = EncryptedFileTarget()
