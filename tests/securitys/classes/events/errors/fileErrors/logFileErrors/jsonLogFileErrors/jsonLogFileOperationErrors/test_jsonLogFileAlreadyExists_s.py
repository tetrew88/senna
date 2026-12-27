"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileAlreadyExists
    target = JsonLogFileTarget()
