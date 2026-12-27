"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileStateError
    target = EncryptedFileTarget()
