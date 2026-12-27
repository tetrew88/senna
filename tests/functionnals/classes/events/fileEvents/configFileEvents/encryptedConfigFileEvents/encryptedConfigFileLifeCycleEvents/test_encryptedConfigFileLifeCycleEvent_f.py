"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileLifeCycleEvents.encryptedConfigFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileLifeCycleEvent
    target = EncryptedConfigFileTarget()
