"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFileName
    target = JsonLogFileTarget()
