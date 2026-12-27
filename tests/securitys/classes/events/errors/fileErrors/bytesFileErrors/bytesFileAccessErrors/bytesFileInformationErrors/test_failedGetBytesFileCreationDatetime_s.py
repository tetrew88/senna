"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFileCreationDatetime
    target = BytesFileTarget()
