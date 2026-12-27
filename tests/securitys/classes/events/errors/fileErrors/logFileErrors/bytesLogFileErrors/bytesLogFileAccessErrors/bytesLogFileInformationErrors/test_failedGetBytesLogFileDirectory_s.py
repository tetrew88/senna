"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFileDirectory
    target = BytesLogFileTarget()
