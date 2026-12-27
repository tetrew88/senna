"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.jsonConfigFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileExpiredError
    target = JsonConfigFileTarget()
