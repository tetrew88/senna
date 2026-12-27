"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileError
    target = EncryptedFileTarget()
