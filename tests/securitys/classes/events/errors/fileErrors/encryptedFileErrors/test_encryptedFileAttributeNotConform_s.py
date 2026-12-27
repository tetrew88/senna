"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileAttributeNotConform
    target = EncryptedFileTarget()
