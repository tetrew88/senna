"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileActiveError
    target = JsonFileTarget()
