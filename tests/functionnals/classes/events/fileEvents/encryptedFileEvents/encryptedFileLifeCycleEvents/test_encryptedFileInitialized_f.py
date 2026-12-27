"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileInitialized
    target = EncryptedFileTarget()
