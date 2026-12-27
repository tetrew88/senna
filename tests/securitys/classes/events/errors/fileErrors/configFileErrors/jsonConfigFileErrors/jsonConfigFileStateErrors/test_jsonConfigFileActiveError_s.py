"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileActiveError
    target = JsonConfigFileTarget()
