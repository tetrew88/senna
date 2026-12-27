"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileStateEvent
    target = EncryptedLogFileTarget()
