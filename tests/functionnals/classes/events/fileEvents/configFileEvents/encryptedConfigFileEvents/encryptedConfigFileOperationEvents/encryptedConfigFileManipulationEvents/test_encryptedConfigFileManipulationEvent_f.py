"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileManipulationEvent
    target = EncryptedConfigFileTarget()
