"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.jsonFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileTagsError
    target = JsonFileTarget()
