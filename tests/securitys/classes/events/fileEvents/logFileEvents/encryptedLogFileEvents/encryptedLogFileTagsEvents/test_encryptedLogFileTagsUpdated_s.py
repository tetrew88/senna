"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileTagsUpdated
    target = EncryptedLogFileTarget()
