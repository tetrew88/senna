"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileWriteEvents.encryptedLogFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileWriteEvent
    target = EncryptedLogFileTarget()
