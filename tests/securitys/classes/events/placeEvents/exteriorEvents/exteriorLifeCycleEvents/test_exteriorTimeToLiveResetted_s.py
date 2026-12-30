"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorTimeToLiveResetted
    target = ExteriorTarget()