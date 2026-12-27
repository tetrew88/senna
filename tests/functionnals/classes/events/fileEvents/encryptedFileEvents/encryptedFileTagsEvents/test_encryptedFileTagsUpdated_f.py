"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileTagsUpdated
    target = EncryptedFileTarget()
