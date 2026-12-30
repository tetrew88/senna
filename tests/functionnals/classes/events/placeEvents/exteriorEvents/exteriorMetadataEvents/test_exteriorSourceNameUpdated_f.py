"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorSourceNameUpdated
    target = ExteriorTarget()