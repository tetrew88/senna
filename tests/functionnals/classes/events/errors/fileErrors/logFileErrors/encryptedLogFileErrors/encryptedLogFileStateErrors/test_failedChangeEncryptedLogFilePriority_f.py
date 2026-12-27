"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedChangeEncryptedLogFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEncryptedLogFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEncryptedLogFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEncryptedLogFilePriority
    target = EncryptedLogFileTarget()
