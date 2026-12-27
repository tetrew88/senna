"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileOperationEvent
    target = EncryptedFileTarget()
