"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileLocked
    target = EncryptedLogFileTarget()
