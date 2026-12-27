"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFilePriorityError
    target = EncryptedFileTarget()
