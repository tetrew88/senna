"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileOperationEvent
    target = EncryptedConfigFileTarget()
