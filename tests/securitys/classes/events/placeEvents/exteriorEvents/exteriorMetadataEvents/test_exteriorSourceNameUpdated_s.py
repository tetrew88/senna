"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorSourceNameUpdated
    target = ExteriorTarget()