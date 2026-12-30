"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorMetadataEvent
    target = ExteriorTarget()