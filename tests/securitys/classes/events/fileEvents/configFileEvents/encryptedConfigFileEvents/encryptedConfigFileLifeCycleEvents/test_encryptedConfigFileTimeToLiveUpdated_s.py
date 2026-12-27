"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileTimeToLiveUpdated
    target = EncryptedConfigFileTarget()
