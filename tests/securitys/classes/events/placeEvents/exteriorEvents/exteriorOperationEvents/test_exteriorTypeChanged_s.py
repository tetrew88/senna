"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorTypeChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorTypeChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorTypeChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorTypeChanged
    target = ExteriorTarget()