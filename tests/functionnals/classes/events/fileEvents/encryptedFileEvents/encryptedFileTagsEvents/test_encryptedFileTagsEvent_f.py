"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileTagsEvent
    target = EncryptedFileTarget()
