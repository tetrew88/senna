"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileAnalyzed import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileAnalyzed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileAnalyzed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileAnalyzed
    target = EncryptedConfigFileTarget()
