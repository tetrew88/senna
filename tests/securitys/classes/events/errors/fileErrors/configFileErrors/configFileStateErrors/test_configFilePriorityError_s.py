"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFilePriorityError
    target = ConfigFileTarget()
