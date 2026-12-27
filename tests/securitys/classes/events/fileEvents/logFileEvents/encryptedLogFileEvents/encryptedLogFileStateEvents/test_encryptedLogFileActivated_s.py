"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileActivated
    target = EncryptedLogFileTarget()
