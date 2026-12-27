"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.encryptedFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileTagsError
    target = EncryptedFileTarget()
