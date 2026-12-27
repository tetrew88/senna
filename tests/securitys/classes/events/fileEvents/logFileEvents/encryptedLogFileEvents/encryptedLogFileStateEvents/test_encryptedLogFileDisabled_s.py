"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileDisabled
    target = EncryptedLogFileTarget()
