"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileAttributeNotConform
    target = JsonFileTarget()
