"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileInactiveError
    target = EncryptedFileTarget()
