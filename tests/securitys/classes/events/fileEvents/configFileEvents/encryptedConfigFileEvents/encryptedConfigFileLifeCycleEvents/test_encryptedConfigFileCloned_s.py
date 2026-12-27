"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileCloned
    target = EncryptedConfigFileTarget()
