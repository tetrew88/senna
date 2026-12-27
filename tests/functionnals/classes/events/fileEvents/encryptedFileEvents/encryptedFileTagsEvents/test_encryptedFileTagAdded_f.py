"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileTagAdded
    target = EncryptedFileTarget()
