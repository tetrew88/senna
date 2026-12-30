"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorModificationDenied
    target = ExteriorTarget()