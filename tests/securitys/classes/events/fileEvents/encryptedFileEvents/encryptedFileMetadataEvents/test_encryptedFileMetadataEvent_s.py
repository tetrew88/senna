"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileMetadataEvent
    target = EncryptedFileTarget()
