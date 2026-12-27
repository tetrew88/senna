"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.jsonConfigFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileWriteError
    target = JsonConfigFileTarget()
