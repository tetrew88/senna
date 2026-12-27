"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileWriteEvents.encryptedLogFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileWriteEvent
    target = EncryptedLogFileTarget()
