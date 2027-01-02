"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessSerializationEvents.personAccessDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessDeserialized
    target = PersonAccessTarget()
