"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileCloned
    target = EncryptedConfigFileTarget()
