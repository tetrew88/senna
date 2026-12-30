"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorModificationDenied
    target = ExteriorTarget()