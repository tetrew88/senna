"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileSourceNameUpdated
    target = EncryptedFileTarget()
