"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.configFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileInformationError
    target = ConfigFileTarget()
