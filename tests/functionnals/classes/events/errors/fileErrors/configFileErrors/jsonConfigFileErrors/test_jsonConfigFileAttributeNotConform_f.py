"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileAttributeNotConform
    target = JsonConfigFileTarget()
