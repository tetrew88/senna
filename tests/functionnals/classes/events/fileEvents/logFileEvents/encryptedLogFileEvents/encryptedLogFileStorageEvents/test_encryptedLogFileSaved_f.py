"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileSaved
    target = EncryptedLogFileTarget()
