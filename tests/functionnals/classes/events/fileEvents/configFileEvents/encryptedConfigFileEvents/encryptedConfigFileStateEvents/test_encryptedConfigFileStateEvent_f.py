"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileStateEvent
    target = EncryptedConfigFileTarget()
