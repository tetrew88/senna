"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileCreated
    target = EncryptedLogFileTarget()
