"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileUnlockedError
    target = EncryptedFileTarget()
