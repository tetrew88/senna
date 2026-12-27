"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileTimeToLiveResetted
    target = EncryptedLogFileTarget()
