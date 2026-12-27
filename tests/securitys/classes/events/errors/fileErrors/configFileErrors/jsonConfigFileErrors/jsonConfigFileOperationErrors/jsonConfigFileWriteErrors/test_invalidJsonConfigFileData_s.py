"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.invalidJsonConfigFileData import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonConfigFileData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonConfigFileData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonConfigFileData
    target = JsonConfigFileTarget()
