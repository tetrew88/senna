"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.encryptedFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileWriteError
    target = EncryptedFileTarget()
