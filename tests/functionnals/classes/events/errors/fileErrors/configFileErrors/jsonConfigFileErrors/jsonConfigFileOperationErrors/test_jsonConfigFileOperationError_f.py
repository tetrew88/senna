"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileOperationError
    target = JsonConfigFileTarget()
