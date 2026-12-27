"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileOperationError
    target = ConfigFileTarget()
