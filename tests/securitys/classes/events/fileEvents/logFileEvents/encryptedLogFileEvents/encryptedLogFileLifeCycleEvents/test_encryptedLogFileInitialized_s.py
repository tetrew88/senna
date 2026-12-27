"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileInitialized
    target = EncryptedLogFileTarget()
