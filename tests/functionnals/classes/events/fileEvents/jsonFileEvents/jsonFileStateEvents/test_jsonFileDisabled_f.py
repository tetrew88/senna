"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileDisabled
    target = JsonFileTarget()
