"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessSerializationEvents.personAccessDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessDeserialized
    target = PersonAccessTarget()
