"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorActivated
    target = ExteriorTarget()