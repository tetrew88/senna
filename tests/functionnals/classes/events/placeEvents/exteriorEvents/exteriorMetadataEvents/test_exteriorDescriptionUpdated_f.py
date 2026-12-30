"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorDescriptionUpdated
    target = ExteriorTarget()