"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileOperationEvent
    target = EncryptedFileTarget()
