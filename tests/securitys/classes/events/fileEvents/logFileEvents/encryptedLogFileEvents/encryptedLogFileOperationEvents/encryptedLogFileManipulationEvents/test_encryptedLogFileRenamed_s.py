"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileRenamed
    target = EncryptedLogFileTarget()
