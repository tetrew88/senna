"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.encryptedFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileLifeCycleError
    target = EncryptedFileTarget()
