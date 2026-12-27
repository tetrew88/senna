"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFilePriorityError
    target = ConfigFileTarget()
