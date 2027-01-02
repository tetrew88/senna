"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personSerializationEvents.personSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonSerialized
    target = PersonTarget()
