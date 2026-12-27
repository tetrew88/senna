"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileAccessDenied
    target = JsonConfigFileTarget()
