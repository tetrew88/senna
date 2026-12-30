"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorRegistered
    target = ExteriorTarget()