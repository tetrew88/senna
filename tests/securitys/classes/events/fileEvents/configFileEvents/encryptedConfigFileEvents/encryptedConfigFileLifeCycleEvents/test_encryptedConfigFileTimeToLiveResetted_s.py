"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileTimeToLiveResetted
    target = EncryptedConfigFileTarget()
