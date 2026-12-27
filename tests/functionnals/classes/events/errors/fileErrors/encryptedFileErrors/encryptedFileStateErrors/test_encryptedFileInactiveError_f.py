"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileInactiveError
    target = EncryptedFileTarget()
