"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileUnregistered
    target = EncryptedLogFileTarget()
