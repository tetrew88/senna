"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileStateChanged
    target = EncryptedLogFileTarget()
