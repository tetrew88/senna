"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileTagAdded
    target = EncryptedLogFileTarget()
