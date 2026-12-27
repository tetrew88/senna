"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileStateError
    target = JsonFileTarget()
