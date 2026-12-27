"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileLifeCycleEvents.encryptedLogFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileCloned
    target = EncryptedLogFileTarget()
