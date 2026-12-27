"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.logFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileInformationError
    target = LogFileTarget()
