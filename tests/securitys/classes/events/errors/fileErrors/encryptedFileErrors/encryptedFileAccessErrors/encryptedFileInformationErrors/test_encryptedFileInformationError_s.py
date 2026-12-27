"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.encryptedFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileInformationError
    target = EncryptedFileTarget()
