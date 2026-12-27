"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileInactiveError
    target = JsonConfigFileTarget()
