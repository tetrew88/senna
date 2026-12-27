"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesFileIdentity
    target = BytesFileTarget()
