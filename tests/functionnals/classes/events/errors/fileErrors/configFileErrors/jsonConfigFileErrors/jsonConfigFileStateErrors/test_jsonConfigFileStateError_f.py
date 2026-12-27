"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileStateError
    target = JsonConfigFileTarget()
