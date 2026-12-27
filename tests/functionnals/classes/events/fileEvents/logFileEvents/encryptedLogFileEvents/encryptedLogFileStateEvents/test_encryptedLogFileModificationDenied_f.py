"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileModificationDenied
    target = EncryptedLogFileTarget()
