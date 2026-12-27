"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileAccessEvent
    target = EncryptedLogFileTarget()
