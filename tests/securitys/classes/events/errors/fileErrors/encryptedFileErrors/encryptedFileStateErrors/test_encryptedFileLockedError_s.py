"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileLockedError
    target = EncryptedFileTarget()
