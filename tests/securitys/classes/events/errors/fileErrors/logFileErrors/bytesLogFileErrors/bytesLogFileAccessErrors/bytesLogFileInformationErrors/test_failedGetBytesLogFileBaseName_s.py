"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFileBaseName
    target = BytesLogFileTarget()
