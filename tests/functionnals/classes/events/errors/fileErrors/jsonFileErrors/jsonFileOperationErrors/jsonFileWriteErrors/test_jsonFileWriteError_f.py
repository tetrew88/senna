"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.jsonFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileWriteError
    target = JsonFileTarget()
