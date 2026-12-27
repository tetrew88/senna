"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFileDirectory
    target = JsonLogFileTarget()
