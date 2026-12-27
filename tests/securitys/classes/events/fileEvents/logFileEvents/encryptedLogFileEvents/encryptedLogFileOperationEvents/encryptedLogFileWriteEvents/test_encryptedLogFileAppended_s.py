"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileWriteEvents.encryptedLogFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileAppended
    target = EncryptedLogFileTarget()
