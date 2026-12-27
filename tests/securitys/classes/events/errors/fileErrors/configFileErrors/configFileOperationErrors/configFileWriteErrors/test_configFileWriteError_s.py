"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.configFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileWriteError
    target = ConfigFileTarget()
