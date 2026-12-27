"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileActivated
    target = JsonFileTarget()
