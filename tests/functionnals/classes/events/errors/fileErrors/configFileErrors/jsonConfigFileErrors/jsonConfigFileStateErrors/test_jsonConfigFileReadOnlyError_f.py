"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileReadOnlyError
    target = JsonConfigFileTarget()
