"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileActiveError
    target = EncryptedFileTarget()
