"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileSerializationEvents.encryptedLogFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileSerializationEvent
    target = EncryptedLogFileTarget()
