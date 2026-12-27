"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileCreated
    target = EncryptedConfigFileTarget()
