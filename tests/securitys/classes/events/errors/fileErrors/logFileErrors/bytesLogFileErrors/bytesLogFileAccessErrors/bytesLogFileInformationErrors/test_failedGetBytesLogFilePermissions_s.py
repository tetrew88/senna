"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFilePermissions
    target = BytesLogFileTarget()
