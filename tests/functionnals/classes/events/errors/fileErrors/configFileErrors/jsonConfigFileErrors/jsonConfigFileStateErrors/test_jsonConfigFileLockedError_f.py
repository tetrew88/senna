"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileLockedError
    target = JsonConfigFileTarget()
