"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileAnalyzed import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileAnalyzed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileAnalyzed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileAnalyzed
    target = EncryptedLogFileTarget()
