"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileRotated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileRotated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileRotated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileRotated
    target = EncryptedLogFileTarget()
