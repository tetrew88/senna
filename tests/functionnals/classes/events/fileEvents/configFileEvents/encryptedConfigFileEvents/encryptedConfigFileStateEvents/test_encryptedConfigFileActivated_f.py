"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileActivated
    target = EncryptedConfigFileTarget()
