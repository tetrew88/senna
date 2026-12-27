"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileActiveError
    target = JsonConfigFileTarget()
