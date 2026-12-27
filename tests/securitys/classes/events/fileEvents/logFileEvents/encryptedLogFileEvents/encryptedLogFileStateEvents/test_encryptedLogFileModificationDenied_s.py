"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileModificationDenied
    target = EncryptedLogFileTarget()
