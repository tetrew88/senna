"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileTimeToLiveResetted
    target = EncryptedLogFileTarget()
