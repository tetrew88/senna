"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileSerializationEvents.encryptedLogFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileSerialized
    target = EncryptedLogFileTarget()
