"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorDescriptionUpdated
    target = ExteriorTarget()