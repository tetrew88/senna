"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetEncryptedFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetEncryptedFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetEncryptedFileModificationDatetime
    target = EncryptedFileTarget()
