"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileRegistered
    target = EncryptedLogFileTarget()
