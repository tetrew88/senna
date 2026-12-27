"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileDeserialized
    target = JsonFileTarget()
