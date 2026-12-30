"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorUpdated
    target = ExteriorTarget()