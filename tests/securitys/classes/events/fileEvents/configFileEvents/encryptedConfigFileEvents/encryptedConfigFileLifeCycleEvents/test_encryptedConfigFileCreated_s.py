"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileCreated
    target = EncryptedConfigFileTarget()
