"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileTagRemoved
    target = JsonFileTarget()
