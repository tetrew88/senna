"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.configFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileTagsError
    target = ConfigFileTarget()
