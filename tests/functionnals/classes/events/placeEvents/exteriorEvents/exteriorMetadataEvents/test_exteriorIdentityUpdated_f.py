"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorIdentityUpdated
    target = ExteriorTarget()