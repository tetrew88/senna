"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileLifeCycleEvent
    target = EncryptedLogFileTarget()
