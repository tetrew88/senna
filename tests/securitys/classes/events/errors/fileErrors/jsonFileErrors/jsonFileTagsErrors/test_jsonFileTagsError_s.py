"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.jsonFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileTagsError
    target = JsonFileTarget()
