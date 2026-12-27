"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileLockedError
    target = EncryptedFileTarget()
