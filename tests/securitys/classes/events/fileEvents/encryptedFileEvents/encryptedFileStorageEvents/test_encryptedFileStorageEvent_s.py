"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileStorageEvent
    target = EncryptedFileTarget()
