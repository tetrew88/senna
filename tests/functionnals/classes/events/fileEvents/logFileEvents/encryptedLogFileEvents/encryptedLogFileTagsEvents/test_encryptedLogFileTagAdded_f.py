"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileTagAdded
    target = EncryptedLogFileTarget()
