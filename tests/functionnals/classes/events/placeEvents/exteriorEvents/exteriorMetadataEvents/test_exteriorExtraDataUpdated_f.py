"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorExtraDataUpdated
    target = ExteriorTarget()