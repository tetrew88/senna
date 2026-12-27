"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileOperationError
    target = JsonConfigFileTarget()
