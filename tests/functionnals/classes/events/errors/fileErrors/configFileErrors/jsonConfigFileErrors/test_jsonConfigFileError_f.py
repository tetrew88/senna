"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileError
    target = JsonConfigFileTarget()
