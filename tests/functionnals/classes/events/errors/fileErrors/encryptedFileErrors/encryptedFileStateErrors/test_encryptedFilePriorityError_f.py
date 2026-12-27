"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.encryptedFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFilePriorityError
    target = EncryptedFileTarget()
