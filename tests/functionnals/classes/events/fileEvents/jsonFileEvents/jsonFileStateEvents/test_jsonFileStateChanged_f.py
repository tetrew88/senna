"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileStateChanged
    target = JsonFileTarget()
