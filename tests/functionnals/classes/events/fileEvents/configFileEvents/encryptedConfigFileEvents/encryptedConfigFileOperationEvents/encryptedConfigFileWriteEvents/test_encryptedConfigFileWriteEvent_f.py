"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileWriteEvent
    target = EncryptedConfigFileTarget()
