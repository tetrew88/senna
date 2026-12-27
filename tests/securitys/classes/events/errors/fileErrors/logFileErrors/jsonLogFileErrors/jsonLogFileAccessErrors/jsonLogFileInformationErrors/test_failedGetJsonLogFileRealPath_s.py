"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFileRealPath
    target = JsonLogFileTarget()
