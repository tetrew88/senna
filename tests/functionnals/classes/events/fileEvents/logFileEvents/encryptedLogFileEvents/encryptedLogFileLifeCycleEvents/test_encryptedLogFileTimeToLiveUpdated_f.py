"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileTimeToLiveUpdated
    target = EncryptedLogFileTarget()
