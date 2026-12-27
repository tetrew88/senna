"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.encryptedLogFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileTagsError
    target = EncryptedLogFileTarget()
