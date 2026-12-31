"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerMetadataEvent
    target = ElementManagerTarget()