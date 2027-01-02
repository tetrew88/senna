"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personSerializationEvents.personDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonDeserialized
    target = PersonTarget()
