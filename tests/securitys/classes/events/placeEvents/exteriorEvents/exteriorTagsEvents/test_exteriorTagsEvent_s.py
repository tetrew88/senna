"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorTagsEvent
    target = ExteriorTarget()