"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileTimeToLiveResetted
    target = EncryptedConfigFileTarget()
