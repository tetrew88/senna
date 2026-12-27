"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileNotConform
    target = EncryptedLogFileTarget()
