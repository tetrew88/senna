"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileUpdated
    target = EncryptedConfigFileTarget()
