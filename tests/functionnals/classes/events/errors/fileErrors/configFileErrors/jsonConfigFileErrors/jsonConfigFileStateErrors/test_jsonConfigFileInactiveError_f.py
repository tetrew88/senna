"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileInactiveError
    target = JsonConfigFileTarget()
