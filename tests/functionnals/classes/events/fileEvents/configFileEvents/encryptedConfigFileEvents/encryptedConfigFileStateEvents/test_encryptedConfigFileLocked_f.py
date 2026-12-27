"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileLocked
    target = EncryptedConfigFileTarget()
