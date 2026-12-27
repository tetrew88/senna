"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedChangeEncryptedFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeEncryptedFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeEncryptedFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeEncryptedFilePriority
    target = EncryptedFileTarget()
