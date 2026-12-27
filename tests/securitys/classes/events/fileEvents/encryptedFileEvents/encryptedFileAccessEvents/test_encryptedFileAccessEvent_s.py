"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileAccessEvent
    target = EncryptedFileTarget()
