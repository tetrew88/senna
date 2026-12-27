"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedAddBytesLogFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddBytesLogFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddBytesLogFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddBytesLogFileTag
    target = BytesLogFileTarget()
