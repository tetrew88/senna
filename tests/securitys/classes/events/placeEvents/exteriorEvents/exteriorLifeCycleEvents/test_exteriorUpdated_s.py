"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorUpdated
    target = ExteriorTarget()