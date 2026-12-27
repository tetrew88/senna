"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileSerializationEvents.encryptedLogFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileDeserialized
    target = EncryptedLogFileTarget()
