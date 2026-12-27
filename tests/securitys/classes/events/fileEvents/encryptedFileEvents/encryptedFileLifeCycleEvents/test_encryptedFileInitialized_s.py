"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileInitialized
    target = EncryptedFileTarget()
