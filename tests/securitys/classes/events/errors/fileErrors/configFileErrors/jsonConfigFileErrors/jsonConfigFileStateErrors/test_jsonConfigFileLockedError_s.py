"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileLockedError
    target = JsonConfigFileTarget()
