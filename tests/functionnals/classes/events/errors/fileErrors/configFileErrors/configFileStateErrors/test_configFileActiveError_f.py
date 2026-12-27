"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileActiveError
    target = ConfigFileTarget()
