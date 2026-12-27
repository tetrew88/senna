"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.encryptedLogFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileLifeCycleError
    target = EncryptedLogFileTarget()
