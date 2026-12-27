"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileTimeToLiveUpdated
    target = EncryptedConfigFileTarget()
