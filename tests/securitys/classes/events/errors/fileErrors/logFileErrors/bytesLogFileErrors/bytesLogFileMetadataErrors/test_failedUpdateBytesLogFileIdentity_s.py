"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesLogFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesLogFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesLogFileIdentity
    target = BytesLogFileTarget()
