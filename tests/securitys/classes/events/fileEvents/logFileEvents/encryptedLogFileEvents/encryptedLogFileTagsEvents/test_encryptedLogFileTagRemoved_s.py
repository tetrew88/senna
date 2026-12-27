"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileTagRemoved
    target = EncryptedLogFileTarget()
