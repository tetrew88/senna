"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileSerialized
    target = JsonFileTarget()
