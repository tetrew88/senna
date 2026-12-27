"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileAccessEvent
    target = EncryptedConfigFileTarget()
