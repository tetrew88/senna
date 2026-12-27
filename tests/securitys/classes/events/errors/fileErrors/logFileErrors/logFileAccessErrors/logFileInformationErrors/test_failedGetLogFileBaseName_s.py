"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFileBaseName
    target = LogFileTarget()
