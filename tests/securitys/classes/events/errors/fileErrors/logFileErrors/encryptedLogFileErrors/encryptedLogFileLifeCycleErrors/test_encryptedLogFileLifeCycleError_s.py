"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.encryptedLogFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileLifeCycleError
    target = EncryptedLogFileTarget()
