"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileOperationError
    target = JsonFileTarget()
