"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileStorageEvent
    target = EncryptedLogFileTarget()
