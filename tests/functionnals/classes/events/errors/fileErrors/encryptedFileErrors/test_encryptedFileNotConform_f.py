"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileNotConform
    target = EncryptedFileTarget()
