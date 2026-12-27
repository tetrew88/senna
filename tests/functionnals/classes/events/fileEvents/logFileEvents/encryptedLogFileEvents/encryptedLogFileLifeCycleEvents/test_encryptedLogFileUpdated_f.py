"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileUpdated
    target = EncryptedLogFileTarget()
