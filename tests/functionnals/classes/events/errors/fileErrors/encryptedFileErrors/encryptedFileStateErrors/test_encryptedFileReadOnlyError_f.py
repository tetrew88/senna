"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileReadOnlyError
    target = EncryptedFileTarget()
