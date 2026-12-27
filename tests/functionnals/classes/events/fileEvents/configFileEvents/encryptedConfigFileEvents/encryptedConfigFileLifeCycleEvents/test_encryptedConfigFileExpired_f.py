"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileExpired
    target = EncryptedConfigFileTarget()
