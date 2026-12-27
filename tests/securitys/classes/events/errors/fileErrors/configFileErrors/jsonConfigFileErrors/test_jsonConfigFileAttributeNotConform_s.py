"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileAttributeNotConform
    target = JsonConfigFileTarget()
