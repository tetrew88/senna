"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileEvent
    target = EncryptedLogFileTarget()
