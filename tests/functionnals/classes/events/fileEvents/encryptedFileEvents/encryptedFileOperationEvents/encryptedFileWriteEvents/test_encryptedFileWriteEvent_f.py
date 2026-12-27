"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileWriteEvents.encryptedFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileWriteEvent
    target = EncryptedFileTarget()
