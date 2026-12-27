"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileComparisonEvents.encryptedFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileComparisonEvent
    target = EncryptedFileTarget()
