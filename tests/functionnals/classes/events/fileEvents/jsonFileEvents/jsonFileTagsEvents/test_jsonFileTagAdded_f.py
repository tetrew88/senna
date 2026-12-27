"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileTagAdded
    target = JsonFileTarget()
