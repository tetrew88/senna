"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileStateEvent
    target = EncryptedLogFileTarget()
