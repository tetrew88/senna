"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.encryptedFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileLifeCycleError
    target = EncryptedFileTarget()
