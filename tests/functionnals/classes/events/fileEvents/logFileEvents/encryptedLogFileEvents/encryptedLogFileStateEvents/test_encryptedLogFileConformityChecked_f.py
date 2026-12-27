"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileConformityChecked
    target = EncryptedLogFileTarget()
