"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileStateChanged
    target = EncryptedConfigFileTarget()
