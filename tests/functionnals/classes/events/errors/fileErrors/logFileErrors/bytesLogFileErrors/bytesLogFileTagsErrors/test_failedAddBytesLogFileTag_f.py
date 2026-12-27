"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedAddBytesLogFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddBytesLogFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddBytesLogFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddBytesLogFileTag
    target = BytesLogFileTarget()
