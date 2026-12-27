"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileStateChanged
    target = EncryptedLogFileTarget()
