"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileAccessDenied
    target = JsonConfigFileTarget()
