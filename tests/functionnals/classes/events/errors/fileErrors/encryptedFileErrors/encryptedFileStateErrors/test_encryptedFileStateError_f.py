"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileStateError
    target = EncryptedFileTarget()
