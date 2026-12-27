"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileOperationEvent
    target = EncryptedLogFileTarget()
