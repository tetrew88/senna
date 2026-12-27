"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFilePermissions
    target = JsonLogFileTarget()
