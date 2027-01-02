"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personSerializationEvents.personDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonDeserialized
    target = PersonTarget()
