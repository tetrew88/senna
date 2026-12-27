"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileOperationEvent
    target = EncryptedLogFileTarget()
