"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileRead
    target = EncryptedLogFileTarget()
