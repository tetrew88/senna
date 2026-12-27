"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFileExtension
    target = JsonLogFileTarget()
