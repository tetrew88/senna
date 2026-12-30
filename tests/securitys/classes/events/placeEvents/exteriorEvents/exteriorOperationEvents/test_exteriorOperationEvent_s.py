"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorOperationEvent
    target = ExteriorTarget()