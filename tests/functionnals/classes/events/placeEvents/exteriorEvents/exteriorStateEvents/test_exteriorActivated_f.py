"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorActivated
    target = ExteriorTarget()