"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileStorageEvent
    target = EncryptedLogFileTarget()
