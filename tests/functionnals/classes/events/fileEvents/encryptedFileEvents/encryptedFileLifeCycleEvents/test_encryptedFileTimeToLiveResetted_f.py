"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileTimeToLiveResetted
    target = EncryptedFileTarget()
