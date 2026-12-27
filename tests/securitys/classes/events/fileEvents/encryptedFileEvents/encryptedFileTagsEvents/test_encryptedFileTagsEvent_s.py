"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileTagsEvent
    target = EncryptedFileTarget()
