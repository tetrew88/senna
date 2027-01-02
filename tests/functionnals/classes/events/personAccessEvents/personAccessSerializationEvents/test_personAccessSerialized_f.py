"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessSerializationEvents.personAccessSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessSerialized
    target = PersonAccessTarget()
