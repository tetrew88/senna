"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFileExtension
    target = BytesLogFileTarget()
