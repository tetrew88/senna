"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileAttributeNotConform
    target = JsonFileTarget()
