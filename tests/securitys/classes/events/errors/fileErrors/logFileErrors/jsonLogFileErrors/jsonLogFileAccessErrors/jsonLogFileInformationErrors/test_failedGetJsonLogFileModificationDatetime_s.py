"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFileModificationDatetime
    target = JsonLogFileTarget()
