"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileLifeCycleEvent
    target = EncryptedLogFileTarget()
