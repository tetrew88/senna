"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileMetadataEvent
    target = EncryptedLogFileTarget()
