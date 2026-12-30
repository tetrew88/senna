"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorTypeChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorTypeChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorTypeChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorTypeChanged
    target = ExteriorTarget()