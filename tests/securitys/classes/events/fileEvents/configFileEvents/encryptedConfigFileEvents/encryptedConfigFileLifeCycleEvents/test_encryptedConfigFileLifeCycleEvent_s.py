"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileLifeCycleEvent
    target = EncryptedConfigFileTarget()
