"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileAccessError
    target = JsonConfigFileTarget()
