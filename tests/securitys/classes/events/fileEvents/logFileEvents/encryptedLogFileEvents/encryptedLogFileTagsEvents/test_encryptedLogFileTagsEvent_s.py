"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileTagsEvent
    target = EncryptedLogFileTarget()
