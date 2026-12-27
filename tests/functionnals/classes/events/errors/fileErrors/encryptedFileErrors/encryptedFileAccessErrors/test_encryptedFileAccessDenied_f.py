"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileAccessDenied
    target = EncryptedFileTarget()
