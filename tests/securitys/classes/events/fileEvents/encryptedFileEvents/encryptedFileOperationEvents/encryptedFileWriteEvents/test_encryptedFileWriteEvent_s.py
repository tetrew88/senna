"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileWriteEvents.encryptedFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileWriteEvent
    target = EncryptedFileTarget()
