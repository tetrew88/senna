"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileCloned
    target = EncryptedFileTarget()
