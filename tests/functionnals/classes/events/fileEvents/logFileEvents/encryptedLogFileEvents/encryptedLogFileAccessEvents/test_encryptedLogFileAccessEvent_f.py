"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileAccessEvent
    target = EncryptedLogFileTarget()
