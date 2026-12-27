"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileSerializationEvents.encryptedFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileSerializationEvent
    target = EncryptedFileTarget()
