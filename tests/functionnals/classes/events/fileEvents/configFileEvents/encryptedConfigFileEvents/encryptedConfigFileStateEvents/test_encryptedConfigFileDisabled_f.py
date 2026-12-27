"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileDisabled
    target = EncryptedConfigFileTarget()
