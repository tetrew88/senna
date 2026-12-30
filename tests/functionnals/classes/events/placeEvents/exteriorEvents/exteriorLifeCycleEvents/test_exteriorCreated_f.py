"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorCreated
    target = ExteriorTarget()