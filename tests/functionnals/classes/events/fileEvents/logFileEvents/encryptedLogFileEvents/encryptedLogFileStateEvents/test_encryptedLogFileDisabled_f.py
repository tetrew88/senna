"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileDisabled
    target = EncryptedLogFileTarget()
