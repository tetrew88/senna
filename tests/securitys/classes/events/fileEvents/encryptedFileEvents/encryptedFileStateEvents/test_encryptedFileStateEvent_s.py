"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileStateEvent
    target = EncryptedFileTarget()
