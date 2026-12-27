"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileOperationError
    target = JsonFileTarget()
