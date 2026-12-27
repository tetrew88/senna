"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileAttributeNotConform
    target = EncryptedFileTarget()
