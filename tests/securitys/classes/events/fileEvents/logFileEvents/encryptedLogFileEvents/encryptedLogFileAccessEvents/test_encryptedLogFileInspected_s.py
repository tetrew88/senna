"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileInspected
    target = EncryptedLogFileTarget()
