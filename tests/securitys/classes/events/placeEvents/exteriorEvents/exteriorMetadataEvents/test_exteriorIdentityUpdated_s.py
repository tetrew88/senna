"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorIdentityUpdated
    target = ExteriorTarget()