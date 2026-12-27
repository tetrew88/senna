"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileActiveError
    target = JsonFileTarget()
