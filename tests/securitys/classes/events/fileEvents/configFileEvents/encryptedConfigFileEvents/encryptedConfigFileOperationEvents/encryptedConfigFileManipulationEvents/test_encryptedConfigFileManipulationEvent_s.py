"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileManipulationEvent
    target = EncryptedConfigFileTarget()
