"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileSerializationEvents.encryptedLogFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileDeserialized
    target = EncryptedLogFileTarget()
