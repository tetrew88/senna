"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileCreated
    target = EncryptedLogFileTarget()
