"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileExpired
    target = EncryptedLogFileTarget()
