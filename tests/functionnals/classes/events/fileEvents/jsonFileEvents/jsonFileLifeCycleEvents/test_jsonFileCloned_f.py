"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileCloned
    target = JsonFileTarget()
