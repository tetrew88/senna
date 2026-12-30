"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorOperationEvent
    target = ExteriorTarget()