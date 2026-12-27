"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileMetadataEvent
    target = EncryptedLogFileTarget()
