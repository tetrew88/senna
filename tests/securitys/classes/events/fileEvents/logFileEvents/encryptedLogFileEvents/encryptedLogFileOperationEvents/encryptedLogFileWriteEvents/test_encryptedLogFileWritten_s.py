"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileWriteEvents.encryptedLogFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileWritten
    target = EncryptedLogFileTarget()
