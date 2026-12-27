"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileStateError
    target = JsonFileTarget()
