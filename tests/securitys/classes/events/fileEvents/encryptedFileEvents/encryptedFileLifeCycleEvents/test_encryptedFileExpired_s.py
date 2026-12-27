"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileExpired
    target = EncryptedFileTarget()
