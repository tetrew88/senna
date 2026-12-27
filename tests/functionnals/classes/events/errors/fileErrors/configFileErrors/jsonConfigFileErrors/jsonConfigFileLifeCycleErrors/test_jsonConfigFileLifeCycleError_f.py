"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.jsonConfigFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileLifeCycleError
    target = JsonConfigFileTarget()
