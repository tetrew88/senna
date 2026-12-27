"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileUpdated
    target = EncryptedLogFileTarget()
