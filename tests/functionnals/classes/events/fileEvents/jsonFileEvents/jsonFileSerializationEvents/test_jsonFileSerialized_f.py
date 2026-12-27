"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileSerialized
    target = JsonFileTarget()
