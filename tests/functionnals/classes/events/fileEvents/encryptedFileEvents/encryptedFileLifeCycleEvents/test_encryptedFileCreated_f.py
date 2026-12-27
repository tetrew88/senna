"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileCreated
    target = EncryptedFileTarget()
