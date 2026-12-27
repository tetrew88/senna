"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileNotConform
    target = EncryptedLogFileTarget()
