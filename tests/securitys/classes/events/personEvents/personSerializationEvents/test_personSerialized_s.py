"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personSerializationEvents.personSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonSerialized
    target = PersonTarget()
