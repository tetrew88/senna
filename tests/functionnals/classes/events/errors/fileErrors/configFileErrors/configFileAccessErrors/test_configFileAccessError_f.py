"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileAccessError
    target = ConfigFileTarget()
