"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileInspected
    target = EncryptedLogFileTarget()
