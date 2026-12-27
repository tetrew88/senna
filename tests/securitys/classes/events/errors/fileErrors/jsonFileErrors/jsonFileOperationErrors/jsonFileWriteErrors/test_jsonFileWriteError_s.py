"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.jsonFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileWriteError
    target = JsonFileTarget()
