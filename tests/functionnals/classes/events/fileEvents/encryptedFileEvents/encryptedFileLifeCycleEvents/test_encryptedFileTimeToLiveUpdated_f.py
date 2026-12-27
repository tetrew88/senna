"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileTimeToLiveUpdated
    target = EncryptedFileTarget()
