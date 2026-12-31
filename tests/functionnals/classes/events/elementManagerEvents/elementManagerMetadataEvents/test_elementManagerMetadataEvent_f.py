"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerMetadataEvent
    target = ElementManagerTarget()