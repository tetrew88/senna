"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedRemoveBytesLogFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveBytesLogFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveBytesLogFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveBytesLogFileTag
    target = BytesLogFileTarget()
