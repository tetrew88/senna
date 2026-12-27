"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileReadOnlyError
    target = JsonConfigFileTarget()
