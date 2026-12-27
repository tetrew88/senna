"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileOperationError
    target = ConfigFileTarget()
