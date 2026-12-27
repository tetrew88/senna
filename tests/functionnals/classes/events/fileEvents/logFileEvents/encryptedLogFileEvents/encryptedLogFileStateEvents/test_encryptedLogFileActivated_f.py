"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileActivated
    target = EncryptedLogFileTarget()
