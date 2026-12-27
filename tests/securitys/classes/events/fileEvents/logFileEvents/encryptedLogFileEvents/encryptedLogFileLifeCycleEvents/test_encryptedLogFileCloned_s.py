"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileCloned
    target = EncryptedLogFileTarget()
