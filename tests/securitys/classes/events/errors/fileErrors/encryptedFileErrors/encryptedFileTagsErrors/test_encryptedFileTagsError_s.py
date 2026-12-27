"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.encryptedFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileTagsError
    target = EncryptedFileTarget()
