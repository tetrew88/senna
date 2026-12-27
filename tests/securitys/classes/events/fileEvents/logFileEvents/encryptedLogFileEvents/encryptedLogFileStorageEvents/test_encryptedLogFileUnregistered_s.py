"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileUnregistered
    target = EncryptedLogFileTarget()
