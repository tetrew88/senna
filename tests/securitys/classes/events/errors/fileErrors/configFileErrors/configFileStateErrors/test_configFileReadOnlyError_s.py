"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileReadOnlyError
    target = ConfigFileTarget()
