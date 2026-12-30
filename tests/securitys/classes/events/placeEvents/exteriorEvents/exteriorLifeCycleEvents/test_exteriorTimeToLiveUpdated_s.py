"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorTimeToLiveUpdated
    target = ExteriorTarget()