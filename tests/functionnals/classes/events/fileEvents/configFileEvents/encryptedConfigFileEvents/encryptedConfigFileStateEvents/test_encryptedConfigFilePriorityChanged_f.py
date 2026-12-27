"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFilePriorityChanged
    target = EncryptedConfigFileTarget()
