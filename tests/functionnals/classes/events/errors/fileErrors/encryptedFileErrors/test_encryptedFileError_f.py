"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileError
    target = EncryptedFileTarget()
