"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileReadOnlyError
    target = JsonFileTarget()
