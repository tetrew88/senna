"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileInitialized
    target = EncryptedLogFileTarget()
