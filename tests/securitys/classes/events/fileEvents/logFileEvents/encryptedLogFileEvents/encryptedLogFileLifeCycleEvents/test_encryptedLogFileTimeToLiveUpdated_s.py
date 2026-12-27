"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileTimeToLiveUpdated
    target = EncryptedLogFileTarget()
