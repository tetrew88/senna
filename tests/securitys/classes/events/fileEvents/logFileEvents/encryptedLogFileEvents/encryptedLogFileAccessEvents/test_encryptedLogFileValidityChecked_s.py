"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileValidityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileValidityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileValidityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileValidityChecked
    target = EncryptedLogFileTarget()
