"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileAccessEvent
    target = EncryptedConfigFileTarget()
