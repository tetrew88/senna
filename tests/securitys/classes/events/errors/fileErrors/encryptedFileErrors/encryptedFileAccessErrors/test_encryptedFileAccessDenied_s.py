"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileAccessDenied
    target = EncryptedFileTarget()
