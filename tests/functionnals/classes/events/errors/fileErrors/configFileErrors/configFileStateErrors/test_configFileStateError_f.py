"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileStateError
    target = ConfigFileTarget()
