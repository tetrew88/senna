"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.configFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileLifeCycleError
    target = ConfigFileTarget()
