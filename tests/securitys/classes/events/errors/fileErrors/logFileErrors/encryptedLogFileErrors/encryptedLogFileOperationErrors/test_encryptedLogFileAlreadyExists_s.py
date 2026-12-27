"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileAlreadyExists
    target = EncryptedLogFileTarget()
