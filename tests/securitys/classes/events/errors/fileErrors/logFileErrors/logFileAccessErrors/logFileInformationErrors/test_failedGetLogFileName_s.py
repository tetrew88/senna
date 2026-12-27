"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFileName
    target = LogFileTarget()
