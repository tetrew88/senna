"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileExpired
    target = EncryptedConfigFileTarget()
