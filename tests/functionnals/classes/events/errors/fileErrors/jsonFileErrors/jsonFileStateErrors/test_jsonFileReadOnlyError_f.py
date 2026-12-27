"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileReadOnlyError
    target = JsonFileTarget()
