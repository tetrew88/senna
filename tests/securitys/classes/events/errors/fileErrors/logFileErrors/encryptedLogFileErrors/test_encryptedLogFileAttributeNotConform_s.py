"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileAttributeNotConform
    target = EncryptedLogFileTarget()
