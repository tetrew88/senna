"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorTagsEvent
    target = ExteriorTarget()