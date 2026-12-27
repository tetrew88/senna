"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileAccessError
    target = EncryptedFileTarget()
