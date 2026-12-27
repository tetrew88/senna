"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFilePriorityChanged
    target = EncryptedLogFileTarget()
