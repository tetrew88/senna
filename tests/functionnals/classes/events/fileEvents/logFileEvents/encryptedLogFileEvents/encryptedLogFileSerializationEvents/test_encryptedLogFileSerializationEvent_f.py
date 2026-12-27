"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileSerializationEvents.encryptedLogFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileSerializationEvent
    target = EncryptedLogFileTarget()
