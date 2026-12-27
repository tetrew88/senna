"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileName
    target = EncryptedFileTarget()
