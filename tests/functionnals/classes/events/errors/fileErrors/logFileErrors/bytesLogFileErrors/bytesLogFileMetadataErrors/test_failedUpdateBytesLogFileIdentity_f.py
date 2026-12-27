"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesLogFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesLogFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesLogFileIdentity
    target = BytesLogFileTarget()
