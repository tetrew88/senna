"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedLogFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedLogFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedLogFileIdentity
    target = EncryptedLogFileTarget()
