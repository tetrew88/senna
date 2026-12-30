"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorSerializationEvents.exteriorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorSerialized
    target = ExteriorTarget()