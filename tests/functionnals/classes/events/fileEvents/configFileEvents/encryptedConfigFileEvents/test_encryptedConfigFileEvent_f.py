"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileEvent
    target = EncryptedConfigFileTarget()
