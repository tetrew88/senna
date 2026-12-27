"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileExpired
    target = EncryptedFileTarget()
