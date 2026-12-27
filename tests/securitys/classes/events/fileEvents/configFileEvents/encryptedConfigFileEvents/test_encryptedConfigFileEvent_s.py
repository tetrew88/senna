"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileEvent
    target = EncryptedConfigFileTarget()
