"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileTagRemoved
    target = EncryptedLogFileTarget()
