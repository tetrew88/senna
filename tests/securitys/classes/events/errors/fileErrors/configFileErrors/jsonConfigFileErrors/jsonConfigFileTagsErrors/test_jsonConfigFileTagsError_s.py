"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.jsonConfigFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileTagsError
    target = JsonConfigFileTarget()
