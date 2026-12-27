"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileComparisonEvents.encryptedFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileComparisonEvent
    target = EncryptedFileTarget()
