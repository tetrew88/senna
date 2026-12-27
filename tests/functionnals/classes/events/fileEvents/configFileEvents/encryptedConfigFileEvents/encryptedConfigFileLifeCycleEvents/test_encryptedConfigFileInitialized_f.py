"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileInitialized
    target = EncryptedConfigFileTarget()
