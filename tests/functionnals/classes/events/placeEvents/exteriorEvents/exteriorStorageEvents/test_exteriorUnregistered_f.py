"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorUnregistered
    target = ExteriorTarget()