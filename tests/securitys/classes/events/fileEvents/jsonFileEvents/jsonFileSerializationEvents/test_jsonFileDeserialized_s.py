"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileDeserialized
    target = JsonFileTarget()
