"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileAttributeNotConform
    target = EncryptedLogFileTarget()
