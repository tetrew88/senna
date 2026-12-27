"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileWriteEvent
    target = EncryptedConfigFileTarget()
