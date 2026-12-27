"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileActiveError
    target = EncryptedFileTarget()
