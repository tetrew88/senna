"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.configFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileTagsError
    target = ConfigFileTarget()
