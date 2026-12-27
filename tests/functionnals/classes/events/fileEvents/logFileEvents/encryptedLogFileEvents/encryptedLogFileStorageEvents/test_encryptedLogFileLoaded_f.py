"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileLoaded
    target = EncryptedLogFileTarget()
