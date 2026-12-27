"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileDisabled
    target = JsonFileTarget()
