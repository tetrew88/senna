"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileReadOnlyError
    target = EncryptedFileTarget()
