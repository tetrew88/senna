"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.jsonConfigFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileLifeCycleError
    target = JsonConfigFileTarget()
