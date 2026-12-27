"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileInitialized
    target = EncryptedConfigFileTarget()
