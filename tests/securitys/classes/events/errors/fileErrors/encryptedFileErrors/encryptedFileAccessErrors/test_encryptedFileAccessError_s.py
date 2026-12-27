"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileAccessError
    target = EncryptedFileTarget()
