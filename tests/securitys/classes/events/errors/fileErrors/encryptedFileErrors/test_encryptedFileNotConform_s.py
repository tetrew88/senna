"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileNotConform
    target = EncryptedFileTarget()
