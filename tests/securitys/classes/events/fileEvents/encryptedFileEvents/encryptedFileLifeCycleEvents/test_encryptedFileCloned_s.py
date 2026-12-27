"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileCloned
    target = EncryptedFileTarget()
