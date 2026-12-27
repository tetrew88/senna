"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileAlreadyExists
    target = ConfigFileTarget()
