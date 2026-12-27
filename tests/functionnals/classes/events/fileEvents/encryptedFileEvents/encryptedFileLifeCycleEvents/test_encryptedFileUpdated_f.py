"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileUpdated
    target = EncryptedFileTarget()
