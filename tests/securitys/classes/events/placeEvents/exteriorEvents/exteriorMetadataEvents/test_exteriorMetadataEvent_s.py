"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorMetadataEvent
    target = ExteriorTarget()