"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileStateEvent
    target = EncryptedConfigFileTarget()
