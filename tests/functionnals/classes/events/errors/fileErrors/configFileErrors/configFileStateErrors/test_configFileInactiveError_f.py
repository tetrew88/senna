"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileInactiveError
    target = ConfigFileTarget()
