"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFileModificationDatetime
    target = BytesFileTarget()
