"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileInspected
    target = JsonFileTarget()
