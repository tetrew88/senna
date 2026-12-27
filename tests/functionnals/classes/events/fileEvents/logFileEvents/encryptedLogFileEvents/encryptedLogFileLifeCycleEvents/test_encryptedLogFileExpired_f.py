"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileExpired
    target = EncryptedLogFileTarget()
