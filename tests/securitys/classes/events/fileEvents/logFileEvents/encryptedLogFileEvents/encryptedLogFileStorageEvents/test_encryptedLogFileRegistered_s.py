"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileRegistered
    target = EncryptedLogFileTarget()
