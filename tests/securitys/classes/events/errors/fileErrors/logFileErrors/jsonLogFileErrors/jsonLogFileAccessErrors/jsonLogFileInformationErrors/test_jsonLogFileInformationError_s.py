"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.jsonLogFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileInformationError
    target = JsonLogFileTarget()
