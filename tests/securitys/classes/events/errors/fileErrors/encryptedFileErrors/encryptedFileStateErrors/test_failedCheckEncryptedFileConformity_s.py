"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedCheckEncryptedFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileConformity
    target = EncryptedFileTarget()
