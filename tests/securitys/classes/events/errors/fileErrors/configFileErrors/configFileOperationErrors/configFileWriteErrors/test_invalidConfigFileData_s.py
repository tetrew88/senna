"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.invalidConfigFileData import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidConfigFileData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidConfigFileData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidConfigFileData
    target = ConfigFileTarget()
