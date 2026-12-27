"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileSymlink
    target = JsonLogFileTarget()
