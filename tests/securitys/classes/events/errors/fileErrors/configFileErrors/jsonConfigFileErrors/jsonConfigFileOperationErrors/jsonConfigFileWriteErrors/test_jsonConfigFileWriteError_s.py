"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.jsonConfigFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileWriteError
    target = JsonConfigFileTarget()
