"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileSerializationEvents.encryptedLogFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileSerialized
    target = EncryptedLogFileTarget()
