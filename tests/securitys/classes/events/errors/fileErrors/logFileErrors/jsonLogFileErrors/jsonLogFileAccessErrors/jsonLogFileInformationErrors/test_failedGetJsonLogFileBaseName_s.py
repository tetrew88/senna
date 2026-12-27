"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFileBaseName
    target = JsonLogFileTarget()
