"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileComparisonEvents.encryptedConfigFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileComparisonEvent
    target = EncryptedConfigFileTarget()
