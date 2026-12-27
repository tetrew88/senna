"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileInspected
    target = EncryptedConfigFileTarget()
