"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileEvent
    target = EncryptedLogFileTarget()
