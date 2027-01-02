"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessSerializationEvents.personAccessSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessSerialized
    target = PersonAccessTarget()
