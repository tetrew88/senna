"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileTagsEvent
    target = EncryptedLogFileTarget()
