"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesFileIdentity
    target = BytesFileTarget()
