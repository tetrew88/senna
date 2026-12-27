"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileConformityChecked
    target = EncryptedLogFileTarget()
