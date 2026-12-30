"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorExtraDataUpdated
    target = ExteriorTarget()