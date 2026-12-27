"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileTagRemoved
    target = EncryptedFileTarget()
