"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorSerializationEvents.exteriorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorDeserialized
    target = ExteriorTarget()