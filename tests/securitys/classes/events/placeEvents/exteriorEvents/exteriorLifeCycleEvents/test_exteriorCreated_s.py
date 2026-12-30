"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorCreated
    target = ExteriorTarget()