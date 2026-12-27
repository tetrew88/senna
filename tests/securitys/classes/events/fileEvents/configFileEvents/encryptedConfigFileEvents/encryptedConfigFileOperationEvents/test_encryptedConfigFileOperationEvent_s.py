"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileOperationEvent
    target = EncryptedConfigFileTarget()
