"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.invalidJsonFileData import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonFileData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonFileData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonFileData
    target = JsonFileTarget()
