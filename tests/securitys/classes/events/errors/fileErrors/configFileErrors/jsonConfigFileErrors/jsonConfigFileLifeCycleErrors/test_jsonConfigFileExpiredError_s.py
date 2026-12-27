"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.jsonConfigFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileExpiredError
    target = JsonConfigFileTarget()
