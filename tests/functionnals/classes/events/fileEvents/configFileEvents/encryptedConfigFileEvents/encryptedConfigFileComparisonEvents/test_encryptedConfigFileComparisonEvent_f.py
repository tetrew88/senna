"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileComparisonEvents.encryptedConfigFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileComparisonEvent
    target = EncryptedConfigFileTarget()
